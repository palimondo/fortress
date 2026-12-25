# Rung O, the skeptic's report

Verdict: **approved**, with four commits of mine. The worker's head was 9141e81c5a. One of its changes reached walk and made a fault there. It is mended. Both steps of the section hold against my programs.

## What I attacked, and what it answered

"Old" is the base's build with caches of its own, "new" the rung's.

**1. The order.** Each program was compiled with its two apis in the folders `one` and `two`, and the other way round.

| program | old: the two layouts | new: the two layouts |
|---|---|---|
| one component over two apis: overloads, generic overloads, an operator, a bracket operator, functional methods, a getter, a method narrowed twice, a trait's two coercions, a closure over an overloaded call | 2 classes differ and 2 have other names | the same 12 files, also under `-XX:hashCode=3`, and on the one library |
| two apis `a.Twins` and `b.Twins`, each with a trait `Same` whose `m` stands at one line and column, narrowed by one object | differ | the same, under three hash modes |
| two such apis with one duplicated declaration | the refusal prints `Ta` or `Tb` with the folder | prints `Tb` both ways, under five hash modes |

The first program, in the layout whose paths sort as the names, gives the same class files on old and new.

An override in an api and one in the object, both over one inherited method, were run with the api's name before and after the component's. All answer `A`, as walk does. So the new order does not reach a call through `overriddenNotProvided`, which takes the first override by place.

**2. The tables.** A generated program for each component name holds objects at a type parameter, in a pair, through a function, and prints them and their boxes.

| component, objects | library | old | new |
|---|---|---|---|
| `String`: `SubString`, `EmptyString`, `CatString` | prelude | all print `String` | their own names, PASS |
| `FortressBuiltin`: `NN16`, `Char` | prelude | VerifyError, 'not assignable to … FNN16' | PASS |
| `FortressLibrary`: `Ratio`, `JavaArrayStore` | prelude | NoClassDefFoundError, FJavaArrayStore | PASS |
| `CompilerBuiltin`: `JavaString`, `Character` | one | VerifyError, 'not assignable to … FJavaString' | PASS |
| `CompilerLibrary`, `CompilerAlgebra`, `CompilerSystem` | one | PASS | PASS |

## The questions

- **Is it right?** Yes, after finding 1. Neither change touches shared state, so I ran no second thread count.
- **Did the test come first?** Yes. The transcript holds the `Expected failure:` line and the failing run of each test on the code before its change: `ApiFolderOrderJUTest` (2 of 2 red at the bytes of `$O.class` and of the component's class), `DeclarationChoiceJUTest` ('expected:<List(Bb, Bb)> but was:<List(Cc, Cc)>'), `ComponentOfUnreadLibraryName` (VerifyError).
- **Does each test say what the specification says?** Yes. "Every component has a unique name, used for the purposes of component linking" (`Specification/basic/components/apis.tex:191-192`) makes the two name programs valid, since the other library is not linked with them.
- **Is it complete?** Two sorts were left (finding 2). No other rung of the batch adds a sort by place: searched in the twelve other branches as they stood. Three sets of library names in the compiler still hold both libraries' names, whichever is read: `NumeralCoercionFold.LIBRARY_APIS`, `CoercionOracle.libraryApis` and the one in `TypeWellFormedChecker`. No run shows a fault; a program would need an api or a component of such a name that declares its own `ZZ32`.
- **Is it the smallest, and fast enough?** Yes. The count stage on the worker's commit, once on each tree, one after the other (4 CPUs, load 12 at each start): base real 2m20.8s, user 2m49.7s; rung real 2m34.0s, user 2m43.5s. `#total 0`, `#locations 0` on both, the tables equal, the two `run.txt` files equal after the trees' paths are replaced. My two edits of the checker came after it; the tables are those of the worker's commit.
- **Has a loud failure become a quiet value?** No.
- **Is the record true?** Each cited line was opened. The report's sentence that every sort of declarations by place asks the one comparison was false, and is now true.

## Findings and repairs

**1. Under walk, one operator got two overload sets (109a4dcc9c, defect).** `OverloadRewriteVisitor` names walk's sets too. There a member is the name as the program writes it, and a component's own member has the place of the reference (`TopLevelEnv.explicitFunctionNames`). The worker's `overloadComparator` ordered by that place where two texts differ. In a component `Aprset` with its own `+`, an operator method named by an `opr` parameter, and a call of `+` before and after it, walk's tree held:

    old     set +{+,FortressLibrary.+,FortressBuiltin.+,ODOT}
    worker  set +{+,ODOT,FortressLibrary.+,FortressBuiltin.+}
            set +{ODOT,+,FortressLibrary.+,FortressBuiltin.+}

The order was no order either: two members of one text were equal, and a third could stand between them. The values were the same, so no program shows it. Walk's sets now go by the text, as on the base. Test first, on the worker's code:

    Expected failure: testWalksSetOfTwoReferences is red on the worker's code, 'the sets of + expected:<1> but was:<2>'; the five others pass
    1) testWalksSetOfTwoReferences ... AssertionFailedError: the sets of + expected:<1> but was:<2>
    Tests run: 6,  Failures: 1

After the repair `ApiFolderOrderJUTest` answers `OK (6 tests)`, and `Aprset` has the old set again.

**2. Two sorts of declarations by place were left (1c81b72c3e, trim).** `ExportChecker.uncoveredAbove` (`:890-901` on the base) compared the whole path, line and column, and `OverloadingChecker.checkOprParameterMethods` sorted by the place's text, path included, which puts line 10 before line 9. Both sort declarations of one file, so no answer changes. Both now ask `STypesUtil.declaredBefore`. `ExportChecker.scala` is rung X's file. My lines merge with X's and D's branches without a conflict (`git merge-tree`).

**3. The report, the record, and a defect beside (cf89cc495c, correction).** The report's table has the two sorts and walk's exception, and the record's lines for F-354 and NEW-O-1 follow. My programs met a defect that the ledger does not hold, NEW-O-3: the checker refuses as ambiguous a dotted call that an `override` and the method of an imported trait that it overrides both take, on both libraries and on the base. `traits.tex`, "Method Declarations", settles it, and walk runs the override. `compiler_tests/XXXOverrideOfImportedTrait.test` holds it; with the trait in the component itself, the harness reports that test red. It is not repaired here, since the section forbids this rung what decides which declaration a call runs. The repair reads as one line: `DeclarationChoice.inherits` compares two names by text, one with its api and one without.

**4. A conflict with rung N (706bc204b7, trim).** The new import in `stringOps.java` stood beside one that N adds. The file now names `ProjectProperties` in full, as its other use does. The class's code is the same (`javap -c`), and N's branch merges without a conflict.

## What was run on the repaired code

After one build and `library-build.sh`, at 1c81b72c3e's code:

    jarcmp.py, the base's caches against the rung's    TOTAL jars 24, … jars differing 0;  TOTAL jars 35, … jars differing 0
    ApiFolderOrder 6, SiblingFolder 1, NeighbourCompiles 14, DeclarationChoice 5, KeptChoice 7, DispatchOrder 6, GenericFinderOrder 1, NamingJUTest 8, OpenedSizeTable 2: all OK
    junit.sh, compiler_tests: the pair ComponentOfUnreadLibraryName, XXXOverrideOfImportedTrait, CoverWider*, GenericCoverCall, CrossComponentCoveredTie*, *OprParam*    OK (21 tests)
    harness-one.sh, the ten programs of tests/ with an opr parameter    OK (10 tests)

The walk programs of `compiler_tests/` were not run old against new: after finding 1's repair walk's order is the base's again, and nothing else of the change is read under walk.
