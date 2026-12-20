<!-- Climb batch 42c, rung Q2: the skeptic's check of the worker's head 875c6b6fde (code 850ad7ce2a): a dotted tie refused unless an override decides it, the checker's words for an unfixed instance, the specification's sentence on a dotted declaration's specificity. -->

# Skeptic: rung Q2 (`rung-checker-dotted-tie-refused`)

Head judged: `875c6b6fde` (the worker's last commit; its last commit of code `850ad7ce2a`). One launch of this role worked the rung. `REPORT.md` and `record.md` are on the branch.

**Verdict: approved.** The change is right, as small as its goal needs, and the record honest, with one correction of citations and of a FACTS limit (`8275b3c620`), which no program observes and which no one contests.

## 1. The stages and the checker's time

The worker's tables are those of its last code state: the `change` count started at 05:01:10 (call `oJSbyr`), after the commit of `850ad7ce2a` at 05:01:01 and its build at 04:59:30 to 05:00:49 (`build2.txt`, 'BUILD SUCCESSFUL'); the distance at 05:03:14 (`Z8eZ2E`). Its count table equals climb batch 42b's gate table (`diff` prints nothing), and `compare.sh` on its distance prints 'DISTANCE SAME   0'. The JFR profile ran after the timing on the same code; the second pass changed no code.

My own count stage, base build and the worker's head, one session, the base first, each under `nice -n 19`, with `compiler.md`'s command (`time explorations/coordinator/tools/checker-count/run.sh $W/count/$N.txt $W/count/$N`): 4 CPUs, `model name: Intel(R) Xeon(R) Processor @ 2.10GHz`, `cpu family: 6`, `model: 207`, `cpu MHz: 2100.000`, booted 2026-12-20 06:43:11 (another boot than the worker's), OpenJDK 25.0.5.1, `FORTRESS_THREADS=1`.

| run | tree | load at start | real | user |
|---|---|---|---|---|
| base | `/home/user/fortress-base42c` at `47ec9dd496` | 0.07 | 129.6 s | 197.5 s |
| change | the worker's tree at `875c6b6fde` (its build of `850ad7ce2a`) | 1.47 | 136.4 s | 199.3 s |

- The two tables are equal, and each equals the worker's (`diff` of my `base.txt` and `change.txt` prints nothing; of my `change.txt` and the worker's `checker-count-postedit.txt`, nothing; of my `base.txt` and the worker's `count/base.txt`, nothing): `#total 0`, `#locations 0`, `#crash none`.
- The two `run.txt` files, each tree's path and scratch folder replaced by one word, are equal (34 lines each), and my `change` one equals the worker's normalised `run-change.norm`.
- The times are the worker's in order of size (its 122.0 s and 107.9 s real): no slowdown, within a smoke test's noise.

## 2. The goal, and its test first

A Fortress program observes the goal: the checker's refusal of a dotted call whose declarations tie. The worker's transcript shows the order:

- 04:54:18 (`DmdMzo`): the test's two files applied alone from `fix.patch`.
- 04:54:25 (`bAbHyK`): `echo "Expected failure: on the base's code the compile reports 4 errors ..."`, then `old-fortress.sh /home/user/fortress-base42c $W/tmp/old-caches junit $W/ProjectFortress/compiler_tests/XXXTwoBoundsMemberAmbiguousChecker.test`, ended 04:54:28:

      File XXXTwoBoundsMemberAmbiguousChecker.fss has 4 errors.
       Saw failure, but did not satisfy compile_err_contains; expected
      File XXXTwoBoundsMemberAmbiguousChecker.fss has 8 errors.
      Tests run: 1,  Failures: 1,  Errors: 0

- 04:54:50 (`GUw2Uq`): `Functionals.scala` from the patch; 04:57:31 (`187uZg`): the first build of the change.
- After the last change of code: `ant testQuick` on `850ad7ce2a`, `tmp/.../testQuick.txt:432`, 'compile .../compiler_tests/XXXTwoBoundsMemberAmbiguousChecker  Saw expected failure'; 'Tests run: 1688, Failures: 0'.

The rewording of step 3 has no test first, as the section says; its key was seen red on the base (`XJEGci`, 'Saw failure, but did not satisfy compile_err_WImatches') and green on `850ad7ce2a` (`HJQ2wL`, 'Saw expected failure', 'OK (1 test)'), and in testQuick (`testQuick.txt:1815`).

## 3. The diff, against the section and the decisions

- `Functionals.scala`: the lines are `fix.patch`'s, line for line (`diff` of the `+`/`-` lines of `fix.patch` and of `git diff 47ec9dd496 683838fffe -- ProjectFortress` prints nothing). One local `def dotted` and one conjunct of `tieType`, in the form of the exclusion conjunct that `9dac09d54e` added (P-181). `Method` is the index class of dotted methods, getters and setters (`compiler/index/Method.java:33`); a functional method's class is `FunctionalMethod extends Function` (`FunctionalMethod.java:35`), so functions and functional methods keep the tie, as the section asks.
- The rule is stated as the decisions state it: P-60's tie stands only where coverage justifies it; the specification gives the coverage case to the Meet Rules for functions and for functional methods alone (`Specification/advanced/overloading.tex:310-322`, `:505-510`), and the overloading check never accepts a dotted pair by coverage (`OverloadingChecker.scala:1058`, `if (fsp != gsp || (isMethod && fsp.isEmpty)) false`). P-181: any other tie is a static error. Neither narrower nor broader.
- `ApplicationError.scala:206`: 'and the call writes them.' becomes 'and the call must write them.'. The section says the error "says that nothing static fixes the call's static arguments and that the call must write them"; the worker kept "its static arguments" (its decision 3). "Its" names the static arguments of the declaration that the message names, which are the ones that the call writes, so the words say what the section asks. I differ on nothing here.
- `XXXOverloadedFnValueGenericArrow.test:5`: the two spellings of the words respelled, its six refusals and its count kept. No other test pins the words (`grep -rln 'nothing static fixes' ProjectFortress/ --include=*.test` lists that file alone).
- `basic/overloading.tex:365-375` and `appendices/changes.tex:7458-7528`: the sentence reads the pair as one tuple, `$(\Ps_0, \Ps) \strictsubtype (\Qs_0, \Qs)$`, "that is, if ... and the receiver type or the parameter type differs": the specification defines $T \strictsubtype U$ as $T \Ovrsubtype U$ and $T \neq U$ (`basic/types-vals-vars.tex:142-146`), and a tuple's subtyping is element by element, so the words state the formula exactly. The box and the entry are in the revision form (`specification.md`): affected section, change, rationale, way back, effect with its departures (R-1438, R-1553, R-1271, each read), original text with its path and lines, route C, and a decision record. The worker's build of the specification ran after the last edit of the text (05:13:09, after the edits of 05:01 to 05:04), 'BUILD SUCCESSFUL' twice, 0 warnings counted.

Nothing to trim: the code is one predicate and one conjunct, and the comment states the premise once.

## 4. Where the fix belongs, and the precedent

`tieType` is the one place that decides whether a tie among a call's candidates is P-60's; its three readers (`Functionals.scala:1319`, `:1506`, `:1519`) take its answer. The precedent, the exclusion conjunct of P-181 (`9dac09d54e`, `git show 9dac09d54e` adds `analyzer.definitelyExcludes` to `tieType` with '(P-181)' in its comment), is followed. The audit placed the cause here and not in the comparison, which already reads the receivers (`CoercionOracle.scala:87-90`, `OverloadingOracle.scala:68-72`, `TypeSchemaAnalyzer.scala:55-59`, each opened). No device was invented.

## 5. The test

`compiler_tests/XXXTwoBoundsMemberAmbiguousChecker`: the family's file (it held R-1113's four cases), one comment line, cites `overloading.tex` and `expressions/field-access.tex` by section, both sections exist ("Overloading Resolution", `basic/overloading.tex:288`; "Dotted Field Accesses", `field-access.tex:12`). Each of its four new cases is a static error by the specification: of `A`'s `s(d: Dog)` and `B`'s `s(a: Animal)`, neither `(A, Dog)` nor `(B, Animal)` is below the other, so no declaration is the most specific, and no `X` declaration provides the meet; P-181 makes it an error. `fortress typecheck` on the program with the rung's build, against the prelude and with `FORTRESS_LIBRARY=one`, gives the eight refusals each time:

    XXXTwoBoundsMemberAmbiguousChecker.fss:26:44-53:
        Ambiguous setter assignment X.w: of the declarations applicable to an argument of type Dog, none is more specific than every other: Dog->(); Animal->().
    XXXTwoBoundsMemberAmbiguousChecker.fss:28:44-49:
        Ambiguous method invocation X.s: of the declarations applicable to an argument of type Dog, none is more specific than every other: Dog->ZZ32; Animal->ZZ32.
    File XXXTwoBoundsMemberAmbiguousChecker.fss has 8 errors.

## 6. My programs, old code against new

Under `tmp/rung-checker-dotted-tie-refused/skeptic/p/`. Old: `old-fortress.sh /home/user/fortress-base42c <tree>/tmp/old-caches compile|run|P.fss`; new: the worker's `bin/fortress` with a private copy of its caches. No program holds a mutable variable, a field write or an `atomic` block that the diff touches, so no four-thread runs.

| Program | old compiled | new compiled | old walk | new walk |
|---|---|---|---|---|
| `SkOverrideDotted`: `object B` and `trait C` with `override m(x: Number)` over `A`'s `m(x: ZZ32)`, calls on `B`, through `A`, through `X extends C`, a numeral, a narrower override's return in `s: String = B.k(n)` | 'B.m', 'B.m', 'B.k', 'B.m', 'C.m', 'C.m', 'C.m' | the same | the same | the same |
| `SkTwoBoundsRelated`: `x.s(Dog)` through `X extends { A, B }`, `A extends B`, both orders | 'A.s' three times | the same | the same | the same |
| `SkTieTyped` and `SkTieTypedBFirst`: R-1535's tie at `ZZ32` and `String` returns, read into `z: ZZ32`, `A` or `B` first in the file | rc 0 | 2 errors, 'Ambiguous method invocation X.s: ... Dog->ZZ32; Animal->String.' | 'PASS' | 'PASS' |
| `SkTieNumeral`: `x.s(5)` and `x.s(n)` for `s(d: ZZ32)` in `A`, `s(a: Number)` in `B` | rc 0 | 3 errors, 'Ambiguous method invocation X.s: of the declarations applicable to an argument of type NaturalNumeral[\1,10,5\], ...' | 'PASS' | 'PASS' |
| `SkTieNumeralExcl`: `x.s(5)` for `s(d: ZZ32)`, `s(a: RR64)`, through an object of both | 'A.s', 'A.s' | the same | the same | the same |
| `SkSameReceiver`: `trait T` with `m(a: Animal)` and `m(d: Dog)`, on an object and through `T` | 'T.m(Dog)', 'T.m(Animal)' twice | the same | the same | the same |
| `SkTraitBothNoMeet`: `trait T extends { A, B }` with no meet, `t.s(Dog)` | 'Invalid overloading of s in trait T', 1 error | the same | 'PASS' | — |

What they show:

- The override's calls name the overriding declaration now and run the same body: `jarcmp.py` on the two `SkOverrideDotted.jar` prints 'DIFFER ... 2 differ', and `javap -c` shows `invokevirtual SkOverrideDotted$B.m:(Lfortress/CompilerBuiltin$Number;)` where the base had `B.m:(Lcom/sun/fortress/compiler/runtimeValues/FZZ32;)`, the override's bridge; `SkTwoBoundsRelated.jar` is 'same'. This is the audit's 7 moved sites' kind, same type and same run.
- The tie is refused also where its return types differ and the call stands in a typed binding, whichever bound comes first: the context's attempt does not turn the refusal into another error.
- A numeral's tie is the numeral's rule's before `tieType` (`Functionals.scala:1496-1500`), unchanged; where the numeral fits both at its default type (`SkTieNumeral`), the tie is refused as for a variable, by P-181.
- The tie that the overloading check already refuses in the unit's own trait keeps that refusal (the held error, fork K1).

The reserved points, each run on the base's code and the rung's: the count stage (section 1) shows no library declaration whose dotted call the change refuses, under the one library; the library order on `850ad7ce2a` (`build2.txt`, 'EXIT=0', five jars) shows none of the prelude's; `fortress typecheck` with `FORTRESS_LIBRARY=one` of the audit's three moved `tests/` programs on step 7's list gives the same output on both (`cmp` silent): `DottedMethodMeetOwnWiderWalk` 'Invalid overloading of m in object O', 1 error; `OverrideInTraitWalk` and `disp0` rc 0. The audit's tally ran on code and tests identical to this base (`git diff --stat 09528d13be 47ec9dd496 -- ProjectFortress/src ProjectFortress/tests ProjectFortress/*_tests Library ProjectFortress/LibraryBuiltin` and microGPT's folders prints nothing). Neither reserved point is reached; fork X29 is not reached.

## 7. The three homes

- R-1535: home 1, `compiler_tests/XXXTwoBoundsMemberAmbiguousChecker.test`.
- NEW-Q2-1 (the functional-method form): a rule settles it (P-181; no covering declaration is known at `T`), so the skill would give it home 2; fork X18 departs from that for a case of a family whose home holds a count of the fixed refusals, the case waiting with its row and probe. Its reproducer ran on `850ad7ce2a` (`typecheck FmTwoBounds.fss`, rc 0, call `M1ij9J`). Right by X18.
- NEW-Q2-2: home 3, reproducer `none`, no program observes the choice (my `SkOverrideDotted` shows the dotted form's choice in the bytes only).
- My programs measured no new defect.

## 8. The ledger and the sibling sites

`ledger.py find` on 'tieType', 'dotted tie', 'first by place', 'two bounds', 'ambiguous dotted', 'override overridden': no row that this change closes or widens beyond R-1535. R-694 (a dotted call with a numeral's coercion beside an override, 'Ambiguous coercion') is the coercion path's sibling of the override's choice, before `tieType`, untouched; R-1407 and R-1286 keep their expected failures (testQuick). The rows that cite the edited files are the worker's lists (my count: 23 on `Functionals.scala`, 43 on `basic/overloading.tex`, 6 on `changes.tex`, none on the others). The sibling site on the other kind, functional methods, is NEW-Q2-1; walk checks no static types. The two new rows pass the template but for the number cell (`ledger.py check --rows` on record.md's lines with `?`: 'rows (or places) failing each rule: number 2'), 946 and 991 characters, notes 435 and 593. No row is filed `CONTESTED`.

## 9. The report

- Provenance: `fortress-gap-ledger.md:807` is R-1535; `basic/overloading.tex:364-367` at the base is the strict sentence; `advanced/overloading.tex:418-420` the tuple; `Functionals.scala:1211-1216` at the base the exclusion conjunct's comment (the conjunct follows at `:1221-1222`); `inference.tex:255-256` the mirror words; the four historical files are in `a874948ac`.
- The whole-suite runs: `ant testQuick` ('BUILD SUCCESSFUL', 1688, 69 and 105 tests, 0 failures) and `ant testOneLibrary` ('BUILD SUCCESSFUL', 892, 0 failures), both on `850ad7ce2a`, the head's code.
- The FACTS hand-overs: true as written, with the corrections below.
- Sentences made false: none but the one edited. I differ on the words for the Subtype Rule for Dotted Methods (`advanced/overloading.tex:206-208`), which `REPORT.md`, section 8, and `record.md`, finding 5, call a sufficient condition that stays true: it is true, but the chapter accepts a pair only by one of its three rules (`advanced/overloading.tex:98-101`), and the Meet Rule for Dotted Methods applies only where neither tuple is below the other (`:418-420`), so as written no rule accepts two dotted methods of one trait whose parameter types are ordered, which both paths accept and order (`SkSameReceiver`, at the base and now). The rung did not make it so, and edits one sentence; the item stays a settled fix for a later specification rung, now with that evidence.

## 10. Names

`dotted` is the only one of its name in `Functionals.scala` and has no namesake in `scala_src` (`grep -rn '\bdotted\b' scala_src` finds comments and this `def`); the test's names are its component's own; the label `revival-dotted-specificity` is defined once (`changes.tex:7459`) and used once (`overloading.tex:370`).

## 11. The failure mode

The rung turns a quiet acceptance into a static error, not the reverse. No loud failure becomes a value.

## 12. The curator's three criteria

- Speed: `top.exists(dotted)` is one pass over the tied candidates, a list of two or three, placed before the costlier tests, so for a dotted tie it ends the test sooner; the times above show no change beyond noise.
- Smallest: one predicate and one conjunct; the audit's other ways (coverage of the tied declarations, receivers in the sameness tests) are larger or wrong (`REPORT.md`, section 3).
- Correct: by the specification's coverage case, the overloading check's premise, P-60 and P-181, and by the programs of section 6.

## The drift check

The site that the diff adds: the declaration that a dotted call names where its candidates tie (`Functionals.scala:1222-1224`), of the kind "the declaration that a call or a read runs". After the change the comprises tie is decided by `tieType` for functions and functional methods, and a dotted tie by `decideByOverride` (`:1308-1311`) or the ambiguity (`:1514-1517`). The search for the thing that it decides, ties among a call's candidates, in `ProjectFortress/src` (`grep -rn -i '\btie\b\|\bties\b\|tieType\|first by place'` over `compiler`, `scala_src`, `runtimeSystem`):

- `Functionals.scala:1496-1500`, `numeralTie`: a tie with a numeral's conversion, decided by the numeral's rule and `moreSpecific`, which reads the receivers; it never takes a dotted tie by place (`case List(c) => Some(c); case _ => None`). Another rule, not a second test of the comprises tie.
- `CoercionOracle.scala:386-400`: a tie of coercions, which are functions, with its coverage test.
- `CodeGen.java:1300-1310`, `:1390-1396`, `:1435`: the order of an override's bridges, by place, so that a compile is reproducible; the bridges forward a call that names the overridden declaration, as through `A` in `SkOverrideDotted`, and decide no call's declaration. `CodeGen.java:10503`: a functional method's comprises tie, unchanged.
- `OverloadingChecker.scala:1058`, `coverageRule`: refuses coverage to a dotted pair of a set. It decides a set's validity, not a call's declaration; `tieType`'s new comment names it as the premise, so that a change of one is read with the other (the audit's boundary note).
- `Functionals.scala:1197`, `declaredOf`'s `case Some(m: Method)`: builds a dotted member's declared arrow; it decides no tie.

No second test of a dotted tie in the checker: no finding.

## Fixes

1. **Correction, `8275b3c620`** (`record.md`, `decision-record.md`): both cited walk's comparison of two dotted methods at `OverloadedFunction.java:3203-3216`, `coercedMoreSpecific`, the choice among candidates applicable only with coercion; the call that the record's run makes, `O.m(n)`, is chosen by `moreSpecificDeclaration` through `atCall` (`:3525-3556`), which reads the receivers too (`sed -n 3517,3556p`). Both are now cited. And the FACTS hand-over on the dotted tie gains its limit: a tie among candidates of which one needs a numeral's conversion goes first to the numeral's rule (`Functionals.scala:1496-1500`), unchanged by the rung (`SkTieNumeralExcl`, 'A.s' on both paths, old and new). No program observes a citation; the opened lines show it right. Settled by the code it cites.

No fix of the change itself; nothing contested; no trim. No count or distance stage ran after my commit, which changes no code: the report's tables are those of the worker's head.

## For the curator

Nothing is a fork or an ask. Three settled fixes for later work, as the worker gives them, the first with the evidence of section 9: the Subtype Rule for Dotted Methods worded to the pair; the inference chapter's 'and the reference writes them' worded to 'must write them'; NEW-Q2-1's coverage test in `tieType`, with its own audit, which also decides NEW-Q2-2.
