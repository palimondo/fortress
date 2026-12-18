<!-- Skeptic of climb batch 42's rung C (rung-checker-dotted-member-path): the getter probe's finished patch checked against the probe's state, the specification and the decisions on record; the count stage run on the base and the head; the rung's tests run on the base's code and the head; eleven programs of the skeptic's own run old against new on both paths; one test case and one record sentence added; verdict approved. -->
# Rung C, the skeptic's check

**Verdict: approved.** The rung is right as the worker left it; I added one case to a test's family and corrected one sentence of `record.md`, both settled, neither contested.

One launch of the skeptic worked this rung: the branch held no commit of a skeptic and no `SKEPTIC.md` when I started, and `tmp/rung-checker-dotted-member-path/skeptic/` did not exist.

- Head judged: `2b6c0d65be` (the worker's). My commits: `4448c744c3` (a test case), `c76a815cc4` (a record sentence), then this file.
- The worker built `4f8c720f2a` in this worktree (its transcript: `ant compileAll` at 16:34:31, the library order at 16:35:46); no code changed after it, and my commits change a test and prose only, so every compiled and walk run below ran that build.

## 1. The tree against the probe's state (reserved point: a difference)

    $ git diff --stat 54b9224944 cc98657cc4 -- explorations/compile-ladder/plan-42/probes/getter-method-checking/prototype.patch; echo "diff exit $?"
    diff exit 0
    $ GIT_INDEX_FILE=<scratch> sh -c 'git read-tree cc98657cc4 && git apply --cached <patch> && git write-tree'
    c3f36f3e1125016d2ddbab479f5322e7dbb7e0b0
    $ git rev-parse 4f8c720f2a^{tree}
    c3f36f3e1125016d2ddbab479f5322e7dbb7e0b0
    $ git diff --name-only 059a990bb5 cc98657cc4 | grep -cv '^explorations/\|^research/\|^\.claude/'
    0

The patch in the tree is the probe's finished one (`54b9224944`, "Getter probe, finish"), the base plus the patch is the tree of `4f8c720f2a` exactly, and no source differs between the probe's base `059a990bb5` and this base. Outside `explorations/`, `git diff --name-only cc98657cc4...2b6c0d65be` names 54 paths, the patch's. No difference: the reserved point is not reached.

## 2. The count stage (check 1), base and head in one session

The worker ran no stage (its section asks none). The diff changes the checker's Scala, so I ran the count stage on the base build and on the head, each alone, as `compiler.md`, "The checker's time", gives a reviewer:

    export W=<this worktree> N=base|change ; time explorations/coordinator/tools/checker-count/run.sh $W/tmp/count/$N.txt $W/tmp/count/$N

| Run | Tree | Seconds | Table |
|---|---|---|---|
| base | `/home/user/fortress-base42` (`cc98657cc4`) | 97.2 (`real 1m37.229s`) | `#total 0`, `#locations 0`, `#crash none` |
| change | this worktree (`2b6c0d65be`) | 93.5 (`real 1m33.531s`) | `#total 0`, `#locations 0`, `#crash none` |

    $ diff base.txt change.txt && echo TABLES_EQUAL
    TABLES_EQUAL
    $ (each run.txt with its tree's path replaced by TREE) cmp base.norm change.norm && echo RUNTXT_EQUAL
    RUNTXT_EQUAL

Machine: 4 CPUs, Intel(R) Xeon(R) Processor @ 2.10GHz, cpu family 6, model 207, cpu MHz 2100.000; booted 2026-12-18 10:00:25; load 0.04 at the start; openjdk 25; `FORTRESS_THREADS=1`. The probe's timing (`PROTOTYPE.md`, "The runs": base 83.7 s, change 84.6 s) was on another machine (model 167, booted 2026-12-17); both pairs show no change in order of size. The results equal the probe's: "Its table equals the base's, and its `run.txt` equals the base's".

## 3. Test first (check 2), and the nine tests (reserved point: a test that fails)

The worker's transcript holds no test run: its calls are the apply, the commit, `ant compileAll`, the library order and the two record files (16:33:21 to 16:46:23). Its section asks none and cites the probe's runs on this code state (`PROTOTYPE.md`, "The finish", "The tests"), which the worker quotes faithfully in REPORT.md section 3.

I ran the rung's compiled tests on the base's code and on the head, with my added case (section 6) first:

    $ echo "Expected failure: on the base's code, XXXAsIfAbstractDeclarationRefused red: ... 'has 4 errors' ...; and, as the probe recorded, XXXTwoBoundsMemberAmbiguousChecker red ('has 3 errors'), SetterTwoBoundsOneApplies red at link (...), XXXGetterSetterMeetRuleInherited red ('Saw wrong failure'), XXX6at red ('Saw wrong failure'); GetterReadMostSpecific and CompoundAssignFieldIntersection green"
    $ old-fortress.sh /home/user/fortress-base42 <tree>/tmp/old-caches junit <tree>/ProjectFortress/compiler_tests/{XXXAsIfAbstractDeclarationRefused,XXXTwoBoundsMemberAmbiguousChecker,SetterTwoBoundsOneApplies,XXXGetterSetterMeetRuleInherited,GetterReadMostSpecific,CompoundAssignFieldIntersection,XXX6at}.test
    File XXXTwoBoundsMemberAmbiguousChecker.fss has 3 errors.
    .../SetterTwoBoundsOneApplies.fss:30:60:  Could not assign an expression of type Animal to field T.v of type Dog.
    .../SetterTwoBoundsOneApplies.fss:52:10-11:  Could not assign an expression of type Cat to field Both.v of type Dog.
    4) .../XXXGetterSetterMeetRuleInherited(...)junit.framework.AssertionFailedError: Saw wrong failure. compile
    Tests run: 10,  Failures: 6,  Errors: 0

    $ ONE_JVM=1 explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh skc ProjectFortress/compiler_tests <the same seven>
    File XXXTwoBoundsMemberAmbiguousChecker.fss has 4 errors.
     Saw expected failure
    . run ProjectFortress/compiler_tests/SetterTwoBoundsOneApplies (489ms) PASS
    OK (10 tests)

    $ explorations/compile-ladder/rung-inference-walk/harness-one.sh <tree>/tmp/.../h1 ProjectFortress/tests/{SetterTwoBoundsOneAppliesWalk,GetterReadMostSpecificWalk,CompoundAssignFieldIntersectionWalk}.fss
    OK (3 tests)
    $ (in ProjectFortress/tests) old-fortress.sh ... SetterTwoBoundsOneAppliesWalk.fss    (and the two others)
    PASS    rc=0   (each of the three)

The base fails exactly as the probe recorded, the two compiled guards and the three walk copies pass on both, and all nine pass on the head: the reserved point is not reached.

One reading to note for `XXX6at`: run through `old-fortress.sh ... junit` from a worktree, its `compile_err_equals` key reads `${STATIC_TESTS_DIR}` as the base build's folder (`/home/user/fortress-base42/ProjectFortress/compiler_tests/Compiled6.at.fss:24:5-8:` in the expected text), while the output names the worktree's, so it is red on the path alone. The probe's red was run that way too. With both paths replaced by one word, the base's output differs from the key at line 29 alone (`Could not assign an expression of type NaturalNumeral[\1,10,3\] to field O.s of type String.` at 29:47 against the respelled `Could not check assignment to field O.s` at 29:5-49), so the red stands for the respelled line.

## 4. The diff (checks 3 and 4)

Read line by line against `field-access.tex`, "Dotted Field Accesses" ("the field access is evaluated to a call to a getter", `:25-26`), `traits.tex`, "Method Declarations" (`:547-575`), `advanced/overloading.tex:67-69` and "The Meet Rule for Dotted Methods" (`:417`), and P-181.

- `checkDottedCall` (`impls/Functionals.scala:2198-2229`) is `checkMethodInvocation`'s body cut at the choice, with a kind of member (`DottedKind`, `:53-57`) and the kind's "has no getter/setter called" words kept from the deleted readers; `checkMethodInvocation` (`:2232-2255`) calls it and keeps its own recording. A read passes `()` as the argument and the expected type, as a method call does (`Misc.scala:376-381`); an assignment passes the right-hand side (`Operators.scala:500-504`) and takes its checked value from the chosen candidate. Nothing else of the dotted call's rules changed: applicability, the most specific, the tie (now refused for a read and an assignment, P-181), the type assumption.
- `isAbstractMethod` (`:114-117`) reads a getter's or setter's declaration with the rule that the deleted `abstractGetter` (`Misc.scala:1087` at the base) read, so the getter's assumption refusal is the same rule in the shared place.
- The overloading check reads getters and setters as dotted methods (`OverloadingChecker.scala:211-216`), each kind a set (`:635-641`); `getterArrow`'s two callers now take `declaredReceiverArrow`, which builds the same receiver and return type for a getter. The three sets keep a getter beside a method of one name unrefused, as at the base; that pair is R-1494, rung G's of run 2 (fork X15).
- The code generator reads the arrow (`CodeGen.java:8783-8786`); `intersectionMethodOwner` keeps its rule for a call with an arrow and loses only the arity guess (`:9078`).
- The desugarers carry the new field (`AssignmentDesugarer.scala:155-158`, `DesugaringVisitor.java:417-421`, `:497-504`); `ExprFactory.makeMethodInvocation` gains the arrow's overload beside its seven (`:188-200`).
- The library's 13 declarations each carry the body that walk ran (section 6, `SkMaybeRangeWalk`, equal old and new), F-82's form.

Nothing in the diff goes past what the tests need: the generated node classes are the build's own output (`git status --short` empty after the worker's build), and every deleted helper is gone with its callers (a grep of `getGetterType`, `getSetterType`, `smaller`, `abstractGetter`, `getterArrow`, `setterParamType`, `takesArgumentOf` over `ProjectFortress/src` prints nothing). No other pick by an order remains in the checker (`grep -rn 'Ordering.fromLessThan\|\.min(\|\.minBy(' ProjectFortress/src/com/sun/fortress/scala_src` prints nothing). I found no trim worth a new code state: `DottedKind`'s integer kinds are the smallest form that the two call sites need.

## 5. The tests against the specification (check 5)

- `XXXTwoBoundsMemberAmbiguousChecker`: `x.fld` and `x.m()` through `{ A, B }` and `{ B, A }`, with `fld`/`m` at unrelated receivers and no more specific one: no statically most applicable declaration, a static error in either order (`overloading.tex:67-69`, P-181). Four errors, right.
- `XXXGetterSetterMeetRuleInherited`: `BothG` inherits `v`'s getters and setters from `A` and `B`, `BothShape` the getters `side` from `Shape` and `Marked`, with no declaration at the meet: the Meet Rule for Dotted Methods refuses each, as the base already refuses the same pair of methods (my `SkTwoAbstractFields`, section 6). Three errors, right.
- `SetterTwoBoundsOneApplies`: `x.v := an` with `an: Animal` through either order has one applicable setter, `B`'s; at run time the most specific that applies runs (`Both`'s for a `Dog`, `B`'s for a `Cat`), as the dotted method `s` beside it. Right, and the same on walk.
- `GetterReadMostSpecific`, `CompoundAssignFieldIntersection`: the most specific getter, and a compound assignment as read and write; right.
- Each test file holds one comment line and cites the specification by file and section. The compiled checker judged each compiled test in the head run above; the walk copies are the same programs (a `diff` against each compiled one differs in the `component` line alone), so the checker's link of the compiled one judges them too.

## 6. My programs, old against new (check 6)

Each compiled (`bin/fortress compile`, `run`) and walked, on the head and on the old code (`old-fortress.sh /home/user/fortress-base42 <tree>/tmp/old-caches ...`), at `FORTRESS_THREADS=1`; the four that write fields (`SkSetCoerce`, `SkSetTupleFn`, `SkDiamond`, `SkSetterGeneric`) were run compiled again at `FORTRESS_THREADS=4`, old and new, with the same output.

| Program (what it does) | New, compiled and walk | Old, compiled and walk |
|---|---|---|
| `SkSetCoerce`: `c.r := 5` into an `RR64` field, `c.a := Dog`, `c.r += 1.5`, `(c.r, c.a) := (2.25, Cat)`, `b.v := Dog` on `Box[\Animal\]`, `br.v := 3` on `Box[\RR64\]` | `r 5.0`, `a dog`, `r2 6.5`, `multi 2.25 cat`, `box dog`, `boxr 3.0` | the same |
| `SkSetTupleFn`: `h.pr := (3, 4)` into a pair field, `g.f := fn x => x + 1` into a `ZZ32 -> ZZ32` field | `pr 3 4`, `f 42` | the same |
| `SkGetterExpected`: a getter redeclared at `Dog` read through `HasW`, `(Wd asif HasW).w`, a `ZZ32` getter read where a `ZZ64` is expected | `w dog`, `asif cat`, `g 7 8` | the same |
| `SkGetterSelf`: getters read on `self` in a trait and an object, a generic object's getter through a type parameter bounded by `Gen[\T\]` | `area 9 twice 18 bigger 27`, `area 9`, `gen x x` | the same |
| `SkDiamond`: a getter and a method of one trait reached through `{ L, Rt }` that both extend it, on a `typecase` binder, and a setter through `{ Cnt, Base }` | `fv 1 fm 2 bv 11`, `n 6`, `cb 6` | the same |
| `SkSetterGeneric`: a setter of a generic trait, `sl.s := x` with `sl: Slot[\T\]`, on the object and through `Slot[\Animal\]` | `slot animal cat`, `slot2 animal dog`, `slot3 animal cat` | the same |
| `SkComprisesSelf`: `self.d` in `trait Q comprises { R }` (R-1071) | compile: `(Q & {R}) has no getter called d`; walk `dd 4` | the same |
| `SkMaybeRangeWalk` (walk; the prelude has no `UniqueItem`): `holds`, `isNothing`, `|m|` on `Maybe` and `UniqueItem`, `isEmpty` of 2D and 3D full, extent, left and right ranges, a size and two sums over 2D ranges | 18 lines, e.g. `unique holds true`, `(0,0)#(3,0) true`, `#(3,0,1) true`, `sum 3` | the same 18 lines |
| `SkTwoAbstractFields`: `trait Tm extends { Tagged, Marked }`, each with `getter tag()` and `tag2()`, no meet; `object Thing(name: String) extends { Named, Labeled }` | compile: 'Invalid overloading of tag in trait Tm' and 'of tag2', 2 errors; walk `name t u` | compile: 'of tag2' only, 1 error; walk `name t u` |
| `SkAsIfSetterAbstract`: `(o asif T).v := 5`, `T`'s setter abstract | compile: 'The type assumptions of this call select an abstract declaration of v, which has no body to run.'; walk: 'The call selects the abstract declaration v(x:FortressLibrary.ZZ32):() ..., which has no body to run' | compile: `CompilerError` 'Can't compile a dispatched call whose arguments are not all type assumptions'; walk the same refusal |
| `SkAsIfSetter`: `(p asif U).w := 7`, `U`'s setter with a body | compile: 'Can't compile a dispatched call whose arguments are not all type assumptions'; walk `w 0 1`, `w2 9 1` | the same |

The command of each row: `tmp/.../skeptic/diff.sh P` (compile, run and walk, new then old), and `t4.sh` for the four-thread runs. Every value agrees between the paths and between old and new, except where the rung means it to differ: the inherited abstract getters refused as the methods beside them already were, and the abstract setter at an assumption refused by the checker where the base's code generator stopped. The last is a behaviour of the change that no test of the patch asserted: I added it to its family's test (section 8). The concrete setter at an assumption stops the code generator on both trees: R-818's assumed-receiver form, where the trait holds a getter and a setter of the name, which the code generator reads as an overloaded `w`.

## 7. The homes (check 7)

The worker's are right: R-1113, R-1073, R-1524 and R-1534 home 1 by the patch's tests; R-1071 home 2, its row and `XXXComprisesSelfGetterCompiled`, with the note; R-1535 open, its row. My programs measured no new defect: the one departure that they show, `SkAsIfSetter`'s code-generator stop, is R-818's, on both trees.

## 8. The ledger, the sibling sites, the fix and the correction (checks 8 and 9)

- `ledger.py find --open --all` on `getter`, `setter`, `field assign`, `asif setter` and the deleted helpers' names prints no open row that the patch decides beyond the four it closes, R-1071, R-1494 (rung G), R-1535 and walk's rows (R-735, R-1304, R-1305, R-1360, R-1513), which are walk's load check or its run, not the compiled choice. R-1071's note fits (`ledger.py note 1071 ... --check`: 'the note (140 characters) fits').
- The sibling site on the other path is walk's: walk dispatches a read and an assignment at run time, so it has no static pick to repair, and it loads an inherited pair with no meet (R-735, as the worker says). No other site of a pick by an order remains in the checker (section 4).
- **Correction, `4448c744c3`:** `ProjectFortress/compiler_tests/AsIfAbstractDeclarationRefused.fss:27`, `:30-38`, and `XXXAsIfAbstractDeclarationRefused.test:1`, `:4`, `:5`: the setter's case, `(P asif V).lbl := "g"` with `V`'s setter abstract, in the family's test that already asserts a functional method's, a dotted method's and a getter's. Red on the base's code (`File AsIfAbstractDeclarationRefused.fss has 4 errors.`, 'Saw wrong failure. compile'), green on the head (`AsIfAbstractDeclarationRefused.fss:27:3-23: The type assumptions of this call select an abstract declaration of lbl, which has no body to run.`, `has 5 errors`, 'Saw expected failure'), the runs of section 3. Settled by the test's own rule, `type-annotation.tex`, "Type Assumption", which its comment cites (`AsIfAbstractDeclarationRefused.fss:1`), and by walk's identical refusal (P-180). A path outside the section's file list: a point to report, reversible.
- **Correction, `c76a815cc4`:** `record.md`'s FACTS entry names the setter's refusal and its test.
- REPORT.md's five provenance lines, opened with `sed -n`, say what they claim: `field-access.tex:25-27`, `traits.tex:424` and `:547-575`, `overloading.tex:417`, `Functionals.scala:2172` and `CodeGen.java:8780-8787` at the base, `OverloadingChecker.scala:635-641`; the historical files' first commit is the conversion's `5a68404fdf`, 2012-07-19 (three checked).
- The record's sentences: F-406's second sentence and F-386's getter clause are false on the head, and the worker's true words are right; F-81 and F-82 stay true. The skill: no sentence false; `compiler.md:158`'s 'has no getter called d' is still the head's word (`SkComprisesSelf`). No sentence of the specification is made false (`grep` as REPORT.md section 5).

## 9. Competing declarations, the failure mode, the curator's criteria (checks 10 to 12)

- **Competing names:** `DottedKind` and `checkDottedCall` are declared once in `ProjectFortress/src`; `OverloadingChecker.isSetter` once (`ExportChecker.isSetterFor` is another name); `ExprFactory.makeMethodInvocation`'s new overload has a signature of its own; the five test names are each used by their own files only (`git ls-files ProjectFortress | grep -c` 2 or 3 each, the `.fss`, `.test` and walk copy).
- **Failure mode:** no loud failure becomes a quiet value. A read typed by the order of the bounds (quiet) becomes a static error; an assignment refused at an object (loud, wrong) compiles and runs the setter that applies; an inherited pair with no meet (quiet) is refused; an abstract setter at an assumption moves from a code-generator stop to a static error; a call on an intersection without an arrow, which no program reaches, now stops with 'Can't find the owner' where it guessed by arity.
- **Speed:** a read and an assignment pass through the dotted call's comparison, over the candidates of one name, usually one; the overloading check reads the getters and setters of each name as a set, the same pairwise check that methods take. The count stage shows no change in order of size (97.2 s base, 93.5 s head). No needless cost.
- **Smallest:** the compiler's hand-written code shrinks by 69 lines net (+152 -221, `PROTOTYPE.md`, "Lines added and removed"), six copies of the choice deleted; nothing over-engineered.
- **Correct:** the tests, my programs and the count stage agree with the specification and P-181.

## The drift check

The rung's diff decides the declaration that a read or an assignment runs, a dispatch choice. Its places:

1. `checkDottedCall` (`impls/Functionals.scala:2198-2229`): the one choice, for a call, a read and an assignment; it records the choice on `MethodInvocation` and `FieldRef` (`Misc.scala:380`, `Operators.scala:504`).
2. `DesugaringVisitor` (`:417-421`, `:497-504`): copies the arrow, chooses nothing.
3. `CodeGen.forMethodInvocation` (`:8783-8786`) reads the arrow; `intersectionMethodOwner` (`:9062-9091`) and `typeVariableMethodOwner` (`:9101-9112`, generic methods only) pick a conjunct that has the declaration the arrow names, a cast target, not a declaration.
4. The branch without an arrow (`CodeGen.java:8787-8792`): reached by no getter's or setter's call on the head (`CompoundAssignFieldIntersection` and my `SkSetCoerce`'s `c.r += 1.5` pass; the compound assignment is rewritten before the checker, `compiler/PreTypeCheckDesugarer.java:111-115`).
5. `OverloadingChecker`'s kind sets (`:635-641`): the overloading check, not a call's choice.

The deleted pickers were the second places; none is left in the checker or the code generator. No finding.

## Where I differ from the worker

- The worker's REPORT.md says no program was run old against new; mine are section 6, and they add the setter's assumption refusal that the patch brings and no test asserted (section 8).
- The three walk copies (`tests/SetterTwoBoundsOneAppliesWalk.fss`, `GetterReadMostSpecificWalk.fss`, `CompoundAssignFieldIntersectionWalk.fss`) hold the compiled tests' programs a second time (each differs from its compiled twin in the `component` line alone), where the batch's fork X18 asks, for a case that shows only on the compiled path, "one compiled test (H, E, T), and no walk copy" (`explorations/coordinator/CLIMB-BATCH-42.md:790`), and the section names the nine tests, the copies among them, as guards (`CLIMB-BATCH-42.md:910`, `:934`). I applied neither reading over the other: the patch is applied whole by the section, and the question is the record's own form, listed for the coordinator.

## For the coordinator and the curator

- form: the section's file list keeps three walk copies of compiled tests that fork X18 says a compiled-only case does not take (above).
- form (the worker's): R-735's notes are at 698 of 700 characters, so walk's half of R-1073 ('binder shape side') has no note there; the record pass adds it when it next rewrites the row.
- settled fix (the worker's, for the batch after): the comment at `CodeGen.java:8788-8789` names the read of a compound assignment as the call without an arrow, which no program reaches (`PreTypeCheckDesugarer.java:111-115`); a later change of that file corrects the words. Left here, since a comment alone does not earn a build and the suites.

## Rules for the skills

- `old-fortress.sh ... junit` on a compiled test that pins `${STATIC_TESTS_DIR}` paths with `compile_err_equals`, run from a worktree, reads the key at the base build's folder and the output at the worktree's, so the test is red on the path alone; compare the two with each path replaced by one word before reading the red as the case's (section 3, `XXX6at`).
