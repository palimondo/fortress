# Skeptic's review of rung L of climb batch 38: the one library's apis and the front end

One launch of this role worked the rung. The worker's head was `d30f71b9e`; the branch already carried `REPORT.md` and `record.md` (the worker committed them in `d30f71b9e`), so the journal step wrote nothing: both `journal-text.py` lines are guarded by `[ -e ... ]`, and the run's directory was found by the label `skeptic:L`. The head after this review is the commit of this file. Verdict: **approved**: the rung is right with the four commits below, none contested.

## 1. The stages

The rung changes no Scala of the checker and no code the build generates for it (`git diff --name-only da7e3d7eb...d30f71b9e`: the library apis, `parser_util/SyntaxChecker.java`, the grammar `parser/MayNewlineHeader.rats` with its generated parsers, `tests/unit_tests/FileTests.java`, tests, the specification, the record), so this review ran no count stage. The worker started both stages at 04:11:22 (call `yMcPYk`), after its last change of code (`af2c33075`, built at 04:04 by `build-1160`); its files under `tmp/rung-library-apis-front-end/` read:

    diff explorations/compile-ladder/climb-batch-37b/gate/checker-count.txt tmp/rung-library-apis-front-end/checker-count-postedit.txt   # no output, exit 0
    #total	0
    #crash	none
    explorations/coordinator/tools/distance/compare.sh explorations/compile-ladder/climb-batch-37b/gate/distance.txt tmp/rung-library-apis-front-end/distance-postedit.txt
    DISTANCE SAME   0

These are the tables of the worker's head. The skeptic's fixes below change `Library/FortressLibrary.fsi` and the syntax check after them; no stage ran on that code state, and the gate's tables on the merged tree are the record. `ant testOneLibrary`, whose `OneLibraryComponents.test` compiles `FortressLibrary` with its export check, passed on it (section 6).

## 2. Test first, from the worker's transcript

Each row's test failed through the harness on the base's code, its `Expected failure:` line echoed in the call that first ran it, before its edit was built:

| row | failing run (call, UTC) | edit or build after it | passing run |
|---|---|---|---|
| R-1159 | `VsgQ3T` 03:47:45, 'Right-hand side has type ZeroIndexed[\ZZ32\], but declared type is PureList.List[\ZZ32\].', `FAILURES!!!` | `PureList.fsi` edited 03:48:16 (`ZcxpC1`) | `junit.sh r1159fix`: `OK (2 tests)` |
| R-1167 | `V39yLC` 03:49:34, 'No such method Maybe[\ZZ32\].getDefault.' | `FortressLibrary.fsi` edited 03:49:54 (`CX8zLV`) | `junit.sh r1167fix`: `OK (1 test)` |
| R-1168 | `57xUcw` 03:51:00, 'For generate, ... @ Library/QuickCheck.fsi:112:5-43 should be a subtype of the ...', 15 errors | QuickCheck edited 03:52:15 (`4rBncF`); the `XXX` form red on the old code at 03:53:19 (`jgD4Ss`) | `junit.sh r1168xxx`: ' Saw expected failure', `OK (1 test)` |
| R-1255, R-1254, R-1160 | `97pPvt` 03:56:56, 'widens cannot modify a method, coerce', 'Syntax Error' at 6:38, ' Failed after load'; the run ended by 03:57:13 (`1EsLk9`) | first build 03:57:20 (`2fSxVX`) | `r1255fix2`, `r1254fix` (`YTDM1n`, after `build-1254`), `walk-r1160-fix` (`bcbckX`): `OK` each |

The two parser tests failed on the base as plain compiles and were then made `typecheck` tests (decision 1 of the report); the worker ran the `typecheck` forms on the old code with their own `Expected failure (old code):` lines (`DEDtSZ` and the next call), each refused as before. The transcript holds the order that `tests-writing.md`, "The order", asks.

## 3. The diff, the precedents, the tests

Each commit does what its row's section and fork L1 (`explorations/coordinator/CLIMB-BATCH-38.md:676`) say, and only that: the api members at the components' headers, `abstract` where the component gives no body (`Library/PureList.fsi:69`); the syntax check's method modifier set widened by `Modifiers.Widens` for a coercion only (`SyntaxChecker.java:301`); the longer `where` alternative first (`MayNewlineHeader.rats:162`), which Rats! factors into one prefix in the generated parsers; `thrownAtLoad` counting a `FortressException` that holds static errors, which only the parse's `ProgramError(result.errors())` builds (`GraphRepository.java:832`; `FortressException(Iterable)` has no other caller). No trim: each edit is in the form of the code around it. The tests exercise their rows, each `.fss` holds one comment line, and each cites the specification by file and section.

My harness probes of R-1160's predicate (`tmp/rung-library-apis-front-end/skeptic/ht/`, `harness-one.sh` on both codes) show it counts the parse's refusal and nothing at run time:

    . interpret .../SkParseRefusal  OK Saw expected refusal at load        (new; old: ' Failed after load')
     Refused at load, but did not satisfy load_exception_contains; expected (SkParseRefusalWrongKey, new)
     Failed after load                                                       (SkRunFailKey, a DIV by zero with load_exception_contains=Division, new and old)

## 4. The differential

Programs under `tmp/rung-library-apis-front-end/skeptic/`, walk and the compiled path, the rung's code against the old code (`old-fortress.sh /home/user/fortress-base38 <tree>/tmp/old-caches`); compiled runs on the new code used a copy of the worker's suite caches (`test-caches/fast-compiler`, `fast-onelibrary`), since the rung's own caches were emptied by its build. No program writes a mutable variable, a field or library state, and the diff touches none, so no run at one and four threads was needed.

| program | walk, new | walk, old | compiled, new | compiled, old |
|---|---|---|---|---|
| `SkWidensCall` (`coerce(x: ZZ32) widens` in an object and in a trait, each called) | 'f(k) = 104', 'g(s) = 3' | 'widens cannot modify a method, coerce' twice | 'Don't know how to compile this kind of FnDecl.' (R-1255) | 'widens cannot modify a method, coerce' |
| `SkWhereShort` (`T widens ZZ32`, `T coerces ZZ32`) | 'short forms 1 2' | the same | runs, 'short forms  1   2' | the same |
| `SkWhereNoWidens` (`T widens or coerces ZZ32` in a coercion without `widens`) | on `d30f71b9e`: 'no widens 3'; after fix 1: 'This where clause constraint is allowed only for a coercion declaration with the reserved word widens.' | 'Syntax Error' at 5:38 | on `d30f71b9e`: compiles and runs, 'no widens  3' | 'Syntax Error' |
| `SkWhereInFunction` (the constraint in a function's `where`) | 'This where clause constraint is allowed only for coercion declarations.' | 'Syntax Error' | | |
| `SkWidensMethod` (a trait's coercion without a body) | 'The coercion body is required.' | the same, and 'widens cannot modify a method' | | |
| `SkPureListSubs` (`l[2]`, `l[1:3]`, `l[1#2]`, `l[0:4:2]`, a generic `l[1:(n - 1)]`, `e[0#0]`) | 'x=30 a=<\|20, 30, 40\|> b=<\|20, 30\|> c=<\|10, 30, 50\|> t=<\|20, 30, 40, 50\|> z=0' | the same | one-library `typecheck`: exit 0 | 4 errors, 'Right-hand side has type ZeroIndexed[\ZZ32\] ...' and 'Function body has type ZeroIndexed[\E\]' |
| `SkPureListOpen` (`l[1:]`, `l[:2]`, `l[#]`, `l[1#]`) | prints all four | | one error, `l[#]` only: 'Right-hand side has type Indexed[\ZZ32,ZZ32\]' (R-1159's new line) | 4 errors |
| `SkConditionGetDefault` (generic over `Condition`, `Just`, `Maybe`) | 'pick j 3', 'pick n dflt', 'm 5 j 3' | the same | one-library `typecheck`: exit 0 | 'No such method Condition[\E\].getDefault.', 'No such method Maybe[\ZZ32\].getDefault.' |
| `SkConditionReverse` (a Maybe's `reverse` bound as a `Condition`) | 'reverse holds true get 5' | | on `d30f71b9e`: 'Right-hand side has type Indexed[\ZZ32,ZZ32\], but declared type is Condition[\ZZ32\].'; after fix 2: accepted | the same refusal |
| `SkPureListMap` (a pure list's `map` and `ivmap` bound as `List`s) | 'map <\|2, 3, 4\|> ivmap <\|1, 3, 5\|>' | | on `d30f71b9e`: 'Right-hand side has type Indexed[\ZZ32,ZZ32\], but declared type is PureList.List[\ZZ32\].' twice; after fix 3: accepted | |
| `SkQuickGenerate` (`genString`, `genList`, `genGenerator`'s `generate` bound at their `T`) | 'generated string true list true gen true' | the same | | |
| `SkShorthands`, `SkOldNames` | 'NEQV true false', 'NSUBSET true false', 'NSUBSETEQ true false'; 'Operator NOTSUBSET is not defined.' | the same | | |

The reserved points, each one program on both codes: `tests/whereTest.fss` (a team test whose `where` clause holds `S widens String`) prints 'Where clasues can be parsed.' under walk on both, and `tests/PureListQuick.fss` 'Succeeded' on both; `tests/TrivialOpenRangeEveryStop` and `tests/TypecaseUndefinedArmWalk` give ' OK Saw expected refusal at load' through the harness on both. No model line changes.

## 5. Findings and fixes

1. **Defect of the change: the constraint `T widens or coerces U` became valid in a coercion without `widens`.** `0ab3e17da` made the alternative reachable, and on its head both paths accepted `SkWhereNoWidens` (table above), where the specification says "The third may be used only in a coercion with the 'widens' reserved word" (`Specification/basic/conversions-coercions.tex:278-279`). Before the rung both refused it, for the wrong reason. The team's front end refuses the constraint outside a coercion (`NodeUtil.checkWhereClauses`, `ProjectFortress/src/com/sun/fortress/nodes_util/NodeUtil.java:1604-1617`) and has no check for a coercion without `widens`. Fix `a6d3751f6`: `SyntaxChecker.forFnDeclOnly` (`ProjectFortress/src/com/sun/fortress/parser_util/SyntaxChecker.java:334-339`), beside its other coercion check, logs 'This where clause constraint is allowed only for a coercion declaration with the reserved word widens.' Ways: there (taken; the rung's file and function, where the team checks a coercion's body); the grammar's `Coercion` action with `NodeUtil.checkCoercionClauses` (`Method.rats:103`), the team's other place, a file no rung of the batch names and a regenerated parser. Settled by that sentence of the specification. Test `parser_tests/XXXWhereWidensOrCoercesWithoutWidens` (a refusal, so `XXX`-named, as `parser_tests/XXXMultipleModifiers.fss`):

       Expected failure: junit.sh reports FAILURES!!! for XXXWhereWidensOrCoercesWithoutWidens: its compile succeeds, so the syntax check's refusal 'This where clause constraint is allowed only for a coercion declaration with the reserved word widens.' is missing
       ONE_JVM=1 explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh skwcbase ProjectFortress/parser_tests XXXWhereWidensOrCoercesWithoutWidens.test     # on d30f71b9e, 05:41:31
        Saw failure, but did not satisfy compile_err_contains; expected
       1) ...XXXWhereWidensOrCoercesWithoutWidens(...CommandTest)junit.framework.AssertionFailedError: Saw wrong failure. compile
       FAILURES!!!
       ... junit.sh skwcfix ... XXXWhereWidensOrCoercesWithoutWidens.test WhereWidensOrCoerces.test WideningCoercionModifier.test     # after the build, 05:42:58
       ProjectFortress/parser_tests/XXXWhereWidensOrCoercesWithoutWidens.fss:6:27-49:
           This where clause constraint is allowed only for a coercion declaration with the reserved word widens.
        Saw expected failure
       OK (3 tests)

   Walk refuses the program with the same message (`bin/fortress ProjectFortress/parser_tests/XXXWhereWidensOrCoercesWithoutWidens.fss`).

2. **Sibling site of R-1167: Condition's api left out its `reverse` getter.** The component declares `getter reverse() : Condition[\E\] = self` (`Library/FortressLibrary.fss:1732`); against the one library the checker typed a Maybe's `reverse` at `Indexed`'s. Fix `0dba8f6ab`: `getter reverse(): Condition[\E\]` in trait `Condition` (`Library/FortressLibrary.fsi:1024`), at the component's header, without `abstract` since the component gives it a body. Settled by fork L1, "Each api states the declaration that its component declares, at the component's header" (`explorations/coordinator/CLIMB-BATCH-38.md:676`). No other member of `Condition` differs but parameter names (`mapReduce`'s `id`/`zero`) and `cond`'s `abstract`, which the api rule asks.
3. **Sibling site of R-1159: PureList's api left out its List's `map` and `ivmap`.** The component declares both answering `List[\G\]` (`Library/PureList.fss:91`, `:93`); the checker typed them at `Indexed`'s. Fix `d944dbb42`: both in trait `List` (`Library/PureList.fsi:83-84`). Settled by fork L1 (`CLIMB-BATCH-38.md:676`). The component's `getter asString(): String` answers the inherited type and needs no api line.

   Tests `one_library_tests/OneLibraryConditionReverse` and `OneLibraryPureListMap`:

       Expected failure: junit.sh reports FAILURES!!! for OneLibraryConditionReverse, its compile refused 'Right-hand side has type Indexed[\ZZ32,ZZ32\], but declared type is Condition[\ZZ32\].'
       Expected failure: junit.sh reports FAILURES!!! for OneLibraryPureListMap, its compile refused 'Right-hand side has type Indexed[\ZZ32,ZZ32\], but declared type is PureList.List[\ZZ32\].' at map and at ivmap
       FORTRESS_LIBRARY=one ONE_JVM=1 explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh skapibase ProjectFortress/one_library_tests OneLibraryConditionReverse.test OneLibraryPureListMap.test     # on d30f71b9e
       ...OneLibraryConditionReverse.fss:7:28-35:
           Right-hand side has type Indexed[\ZZ32,ZZ32\], but declared type is Condition[\ZZ32\].
       ...OneLibraryPureListMap.fss:8:23-63:
           Right-hand side has type Indexed[\ZZ32,ZZ32\], but declared type is PureList.List[\ZZ32\].
       Tests run: 2,  Failures: 2,  Errors: 0
       ... junit.sh skapifix ... OneLibraryConditionReverse.test OneLibraryPureListMap.test OneLibraryMaybeGetDefault.test OneLibraryPureListRangeSubscript.test OneLibraryPureListImport.test
       OK (5 tests)

4. **Corrections** (`7316c5feb`): the report's precedent line cited `Library/FortressLibrary.fsi:1094` for Just's `getDefault`, which on the worker's head was `opr |self| : ZZ32` (`:1095` there); with fix 2 the citations into that file move, and `REPORT.md` and `record.md` now cite `:1028` (Condition's `getDefault`), `:1096` (Just's), `:1460` (Indexed's open-range subscript, in R-1159's new line) and `:1015-1046` (Condition). Appendix I's new entry quotes the Working Draft's table frame too, so it now cites lines 529, 531, 544--549 and 564 of `Specification-1.0-frozen/preliminaries/overview.tex` (`\begin{tabular}` is `:531`, `\end{tabular}` `:564`). `record.md` gains findings 10 to 13 and their place in the FACTS hand-over and the revival change.
5. **Read in the code, no run shows it:** PureList's api declares `append(f:List[\E\]): List[\E\]` in trait `List` (`Library/PureList.fsi:56`), which the component's trait `List` does not declare (`Library/PureList.fss:41-96`); no stage runs the export check on PureList, whose one-library compile stops at `Library/PureList.fss:499` first (R-837). Recorded in `record.md`, finding 13.

## 6. The suites on the skeptic's code

After the last fix (`d944dbb42`; `7316c5feb` changes no code), one after another in the rung's tree:

    ant testSystem       BUILD SUCCESSFUL, Total time: 4 minutes 5 seconds; shards 234 + 235 + 231 + 229 = 929, 0 failures
    ant testQuick        BUILD SUCCESSFUL, Total time: 8 minutes 28 seconds; compiler "Tests run: 1898, Failures: 0, Errors: 0", othercompiler 263, library 86, 0 failures
                         " compile .../parser_tests/XXXWhereWidensOrCoercesWithoutWidens  Saw expected failure"
    ant testOneLibrary   BUILD SUCCESSFUL, Total time: 3 minutes 43 seconds; "Tests run: 73, Failures: 0, Errors: 0"
    ant testParser       BUILD SUCCESSFUL; "Tests run: 191, Failures: 0, Errors: 0"

## 7. Homes, the ledger, the report

- Homes: the worker's list (REPORT.md, section 12) holds; the three defects measured here are home 1, each by its plain or refusal test above, and need no row.
- R-1255's new line widens its claim to the code generator's refusal; `ledger.py find --open 'compile this kind of FnDecl'` prints only R-701, which holds the contract guard of the same condition (`CodeGen.java:3543`), another gap, so the row keeps the cause. R-1159's new line narrows to `l[#]` (my `SkPureListOpen`: only `l[#]` is refused). NEW-L-1: `find --open` on 'Not yet implemented', 'non-type where', 'KindEnv' prints no row with a `bool` where-clause binding; R-26 holds dimensions and units.
- R-1168 closes on its `XXX` test's `compile_err_does_not_contain=For generate`: the compile's other ten errors are in `Library/Random.fsi`, which R-1233, open, holds (its new line names the test). No error of QuickCheck remains, so the section's case for a whole new line of R-1168 did not arise.
- The report's provenance lines were opened with `sed -n`: each says what its line holds, but for the precedent line corrected above. Sentences of the specification made false: none, by the rung or by the fixes (`Specification/fortress/preamble.tex:77`, "widening coercion" among the features not yet supported, stays true; `Specification/appendices/changes.tex:6632-6634` too).
- Competing declarations: each test component name occurs once in the tree.
- The failure mode: the rung turns two refusals into acceptance. A coercion's `widens` now passes the front end, and walk applies the coercion as an ordinary one (`SkWidensCall`: 'f(k) = 104'); the automatic widening of `conversions-coercions.tex`, section "Automatic Widening", is not built, as the preamble says, so a program's `widens` has no meaning of its own on either path; no run here measures a widest-need result, and no row holds it. The constraint `T widens or coerces U` is accepted with `widens` and, after fix 1, refused without it; the checker uses it nowhere (the worker's reading of `scala_src`).

## 8. Where I differ from the worker

- The worker's precedent search counted no other sites ("No precedent repaired the same defect in the same file"); the sibling members of the two traits it edits, `Condition`'s `reverse` and `List`'s `map` and `ivmap`, were such sites, now fixed.
- The worker read the specification's restriction of the third constraint to a widening coercion (its decision 1) but did not run a coercion without `widens`; fix 1 holds the restriction.

## Commits of this review

- `a6d3751f6` Skeptic's fix: the syntax check refuses the where constraint 'T widens or coerces U' in a coercion without widens (settled: `conversions-coercions.tex:278-279`)
- `0dba8f6ab` Skeptic's fix: Condition's api states its reverse getter (settled: fork L1, `CLIMB-BATCH-38.md:676`)
- `d944dbb42` Skeptic's fix: PureList's api states its List's map and ivmap (settled: fork L1)
- `7316c5feb` corrections to `REPORT.md`, `record.md` and Appendix I's new entry
